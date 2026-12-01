//
//  Log+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Log+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Log (CoreDataProperties)

+ (NSFetchRequest<Log *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *delta;
@property (nonatomic) int64_t tags;
@property (nullable, nonatomic, retain) NSData *x;
@property (nonatomic) float kappa;
@property (nullable, nonatomic, retain) Node *_u;

@end

NS_ASSUME_NONNULL_END
