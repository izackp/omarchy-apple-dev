//
//  Photo+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Photo+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Photo (CoreDataProperties)

+ (NSFetchRequest<Photo *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSURL *date;
@property (nonatomic) int64_t i18n;
@property (nullable, nonatomic, copy) NSDate *ID;
@property (nullable, nonatomic, copy) NSNumber *x;
@property (nonatomic) double parent;
@property (nullable, nonatomic, copy) NSURL *owner4;

@end

NS_ASSUME_NONNULL_END
