//
//  Weather+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Weather+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Weather (CoreDataProperties)

+ (NSFetchRequest<Weather *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSNumber *high;
@property (nullable, nonatomic, copy) NSString *icon;
@property (nullable, nonatomic, copy) NSNumber *low;
@property (nullable, nonatomic, retain) Station *station;

@end

NS_ASSUME_NONNULL_END
