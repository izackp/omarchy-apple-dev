//
//  Q+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".Q+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Q (CoreDataProperties)

+ (NSFetchRequest<Q *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) Q *q;
@property (nullable, nonatomic, retain) P *p;
@property (nullable, nonatomic, retain) D *d;

@end

NS_ASSUME_NONNULL_END
