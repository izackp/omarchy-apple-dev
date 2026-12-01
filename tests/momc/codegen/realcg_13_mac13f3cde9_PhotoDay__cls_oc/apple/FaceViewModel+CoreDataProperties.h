//
//  FaceViewModel+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".FaceViewModel+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface FaceViewModel (CoreDataProperties)

+ (NSFetchRequest<FaceViewModel *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, retain) NSData *imageBinary;
@property (nullable, nonatomic, copy) NSString *source;

@end

NS_ASSUME_NONNULL_END
